
original_text = """P R O F I L E
I  a m  a n  a m b i t i o u s  B . T e c h
s t u d e n t  c u r r e n t l y
s p e c i a l i z i n g  i n  C o m p u t e r
S c i e n c e  a n d  E n g i n e e r i n g
( C S E ) .  B a s e d  i n
B e r h a m p u r ,
O d i s h a . C o m p l e t e  m y
g r a d u a t i o n  i n  2 0 2 7 .  E a g e r
t o  a p p l y  g r o w i n g  t o
t e c h n i c a l  k n o w l e d g e ,
a c t i v e l y  s e e k i n g
o p p o r t u n i t i e s  t o  l e a r n
a n d  i n n o v a t e  i n  t h e  t e c h
f i e l d .
C O N T A C T  M E
9 9 3 8 3 1 5 2 8 4
j e n a s o m y a p r a k a s h j e
n a @ g m a i l . c o m
A m b i l a p a l l i , G a n j a m ,
P i n - 7 6 1 1 0 3
E D U C A T I O N
B . T e c h , C o m p u t e r  S c i e n c e  &  E n g i n e e r i n g
V i g n a n  I n s t i t u t e  O f  T e c h n o l o g y  A n d
M a n a g e m e n t ( V I T A M ) , B r a h m a p u r
H i g h e r  S e c o n d a r y ( x i i ) , C H S E ( O d i s h a )
S c i e n c e
L A N G U A G E
E n g l i s h
H i n d i
S K I L L S
H T M L
S O M Y A  P R A K A S H  J E N A
B a s i c  P y t h o n
S l i d e  p r e s e n t a t i o n
S t u d e n t
2 0 2 1 - 2 0 2 3
K a b i s u r y a  B a l a d e v  B i g y a n  H i g h e r
S e c o n d a r y  S c h o o l ,  K a b i s u r y a n a g a r
2 0 2 3 - 2 0 2 7
M a t r i c u l a t i o n ( x ) , B S E ( O d i s h a )
G o v t . U . G . H i g h  S c h o o l , T a n k a c h h a i
2 0 2 0 - 2 0 2 1
O d i a"""

# Simple heuristic: If many lines have spaces between every char, try to collapse them.
# The text "P R O F I L E" -> "PROFILE"
# "I  a m" -> "I am"
# It seems single spaces between chars, double spaces between words?
# Let's try replacing "  " with "TEMP_SPACE", then removing " ", then "TEMP_SPACE" -> " "

def clean_text(text):
    lines = text.split('\n')
    cleaned_lines = []
    for line in lines:
        # Check if line looks like "C h a r s"
        if len(line) > 2 and line[1] == ' ':
            # Heuristic: replace double space with placeholder, remove single space, restore placeholder
            # But the OCR output varies.
            # "I  a m" -> "I am"
            # It seems fairly consistent
            line = line.replace("  ", " %SPACE% ")
            line = line.replace(" ", "")
            line = line.replace("%SPACE%", " ")
        cleaned_lines.append(line)
    return "\n".join(cleaned_lines)

print(clean_text(original_text))
