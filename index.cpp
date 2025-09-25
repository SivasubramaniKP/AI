#include <iostream>

class Shape {
public:
    virtual int area() {
        std::cout << "AREA IS NOT DEFINED";
    }

    virtual int perimeter() {
        std::cout << "PERIMETER NOT DEFINED";
    }
};

class Square : public Shape {
public:
    int side;
    Square(int side) : side(side) {}
    int area() override 
    {
        return side * side;
    }
};

int main() {
    Shape *shape;
    Square *square = new Square(10);
    shape = square;
    std::cout << "AREA OF THE SQUARE IS " << shape->area();
}
