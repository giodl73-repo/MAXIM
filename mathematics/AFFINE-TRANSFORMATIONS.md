# Affine transformations

An affine transformation of the plane has the form $T(x)=Ax+b$, with a matrix $A$ and a translation vector $b$. The matrix determines what happens to differences between points. The translation moves every resulting point by the same vector, so $T(0)=b$. [@r46BrownAffine]

## Why lines stay straight

Write the points of a line as $p+tv$, where $v$ is a nonzero direction vector and $t$ is a scalar. The image is $Ap+b+tAv$. If $A$ is invertible, $Av$ is nonzero, so the image is a line. Parallel directions remain parallel and ratios along a line, such as the location of a midpoint, are preserved. Lengths and angles can change. If $A$ is singular, a line can collapse to a point when its direction belongs to the kernel of $A$. [@r46BrownAffine]

## Composition and order

If $F(x)=Ax+b$ and $G(x)=Cx+d$, then $F(G(x))=ACx+Ad+b$. The linear parts multiply, and the first translation is acted on by the second map's linear part. For $F(x,y)=(2x,y)$ and $G(x,y)=(x+1,y)$, applying $G$ and then $F$ sends the origin to $(2,0)$. Applying $F$ and then $G$ sends it to $(1,0)$. Swapping the order changes whether the one-unit shift is also stretched. [@r46BrownAffine]

## See also

- [Linear algebra](06-LINEAR-ALGEBRA.md)
