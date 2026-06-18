# { "Depends": "py-genlayer:1jb45aa8ynh2a9c9xn3b7qqh8sm5q93hwfp7jqmwsfhh8jpz09h6" }
import json
from genlayer import *


class TruthOracle(gl.Contract):
    verdicts: TreeMap[Address, TreeMap[str, str]]
    credits: TreeMap[Address, u256]

    def __init__(self):
        pass

    def _verify_claim(self, url: str, claim: str) -> dict:
        def fetch_and_verify() -> str:
            web_data = gl.get_webpage(url, mode="text")

            task = f"""
You are a fact-checking oracle. Given a web page and a claim, determine if the claim is supported by the page content.

WEB CONTENT:
{web_data}

CLAIM TO VERIFY:
{claim}

Respond ONLY in this JSON format:
{{
    "verdict": str,  // "TRUE", "FALSE", or "INCONCLUSIVE"
    "confidence": int,  // 0-100
    "evidence": str  // short quote or summary from the page
}}
"""
            result = gl.exec_prompt(task).replace("```json", "").replace("```", "")
            return json.dumps(json.loads(result), sort_keys=True)

        result_json = json.loads(gl.eq_principle_strict_eq(fetch_and_verify))
        return result_json

    @gl.public.write
    def submit_claim(self, url: str, claim: str):
        sender = gl.message.sender_address
        claim_id = str(len(self.verdicts.get(sender, {})))

        if sender not in self.verdicts:
            self.verdicts[sender] = {}

        self.verdicts[sender][claim_id] = json.dumps({
            "url": url,
            "claim": claim,
            "status": "pending"
        })

        result = self._verify_claim(url, claim)
        self.verdicts[sender][claim_id] = json.dumps(result)

        if sender not in self.credits:
            self.credits[sender] = 0
        self.credits[sender] += 1

    @gl.public.view
    def get_verdict(self, user: str, claim_id: str) -> str:
        addr = Address(user)
        return self.verdicts.get(addr, {}).get(claim_id, "{}")

    @gl.public.view
    def get_credits(self, user: str) -> int:
        return self.credits.get(Address(user), 0)

    @gl.public.view
    def get_all_verdicts(self, user: str) -> dict:
        addr = Address(user)
        return {k: v for k, v in self.verdicts.get(addr, {}).items()}
