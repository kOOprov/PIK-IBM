#include <iostream>
#include <cmath>
#include <clocale>
#include <cstdlib>
using namespace std;

class Equation {
public:
    double a, b, c;

    Equation(double a, double b, double c) {
        this->a = a;
        this->b = b;
        this->c = c;
    }

    void solve() {
        double d = b * b - 4 * a * c;
        cout << "Дискриминант: " << d << endl;
        if (d < 0) {
            cout << "Нет корней" << endl;
            return;
        }
        double t1 = (-b + sqrt(d)) / (2 * a);
        double t2 = (-b - sqrt(d)) / (2 * a);
        if (t1 < 0 && t2 < 0)
            cout << "Нет корней" << endl;
        if (t1 >= 0)
            cout << "x = " << sqrt(t1) << " " << -sqrt(t1) << endl;
        if (t2 >= 0 && d > 0)
            cout << "x = " << sqrt(t2) << " " << -sqrt(t2) << endl;
    }
};

double read_number() {
    double x;
    while (!(cin >> x)) {
        cin.clear();
        cin.ignore(1000, '\n');
        cout << "Это не число, введите снова: ";
    }
    return x;
}

int main(int argc, char* argv[]) {
    setlocale(LC_ALL, "Russian");
    double a, b, c;
    if (argc == 4) {
        a = atof(argv[1]);
        b = atof(argv[2]);
        c = atof(argv[3]);
    }
    else {
        cout << "A = ";
        a = read_number();
        cout << "B = ";
        b = read_number();
        cout << "C = ";
        c = read_number();
    }
    Equation eq(a, b, c);
    eq.solve();
    return 0;
}
