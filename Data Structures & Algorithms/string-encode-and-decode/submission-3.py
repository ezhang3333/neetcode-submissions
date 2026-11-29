class Solution:
    def encode(self, strs: List[str]) -> str:
        encodedString = ""
        for wordToEncode in strs:
            prefix = f"{len(wordToEncode)}#"
            encodedString += (prefix + wordToEncode)
        return encodedString
    

    def decode(self, s: str) -> List[str]:
        decodedStringList = []
        while len(s) > 0:
            delimiterArr = s.split('#')
            lenNum = len(delimiterArr[0]) + 1
            lengthToExtract = int(delimiterArr[0])
            decodedStringList.append(s[lenNum:lenNum + lengthToExtract])
            s = s[lenNum + lengthToExtract:]
        return decodedStringList
