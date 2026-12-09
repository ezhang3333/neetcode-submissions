class Solution:
    def simplifyPath(self, path: str) -> str:
        if path[0] != "/":
            return "/"

        stack = []
        candidates = path.split("/")

        for candidate in candidates:
            if candidate == "" or candidate == ".":
                continue

            if candidate == "..":
                if stack:
                    stack.pop()
                continue
        
            stack.append(candidate)

        print(stack)
        if len(stack) == 0:
            return "/"
        else:
            return "/" + "/".join(stack)