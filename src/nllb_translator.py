import torch
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer


class NLLBTranslator:
    def __init__(self):
        model_name = "facebook/nllb-200-distilled-600M"
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)
        self.model = AutoModelForSeq2SeqLM.from_pretrained(model_name)

        self.device = "cuda" if torch.cuda.is_available() else "cpu"
        self.model.to(self.device)

        # ★ 正しい forced_bos_token_id の取得方法
        self.ja_id = self.tokenizer.convert_tokens_to_ids("jpn_Jpan")

    def translate(self, text: str) -> str:
        inputs = self.tokenizer(text, return_tensors="pt").to(self.device)
        outputs = self.model.generate(**inputs, forced_bos_token_id=self.ja_id)
        return self.tokenizer.decode(outputs[0], skip_special_tokens=True)
