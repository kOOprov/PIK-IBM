from abc import ABC, abstractmethod


class Function(ABC):

    @abstractmethod
    def value(self, x):
        pass

    @abstractmethod
    def derivative(self):
        pass
