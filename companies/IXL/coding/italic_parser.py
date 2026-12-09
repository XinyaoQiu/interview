def italic(text):
    return ("italic", text)


def not_italic(text):
    return ("not_italic", text)


def parse_italic(s):
    ans = []
    i = j = cnt = 0

    def emit(text):
        if text:
            ans.append(italic(text) if cnt else not_italic(text))

    while j < len(s):
        if s.startswith("<i>", j):
            emit(s[i:j])
            j += 3
            i = j
            cnt += 1
        elif s.startswith("</i>", j):
            if cnt == 0:
                return None
            emit(s[i:j])
            j += 4
            i = j
            cnt -= 1
        else:
            j += 1

    if cnt > 0:
        return None

    emit(s[i:j])
    return ans


print(parse_italic("this is not italic<i>this is italic</i>this is another not italic<i>this is another italic</i>"))
print(parse_italic("<i>start italic</i>end plain"))
print(parse_italic("a<i>b<i>c</i>d</i>e"))
print(parse_italic("plain only"))
print(parse_italic(""))
print(parse_italic("<i></i>"))
print(parse_italic("a</i>b"))   # None
print(parse_italic("a<i>b"))    # None
