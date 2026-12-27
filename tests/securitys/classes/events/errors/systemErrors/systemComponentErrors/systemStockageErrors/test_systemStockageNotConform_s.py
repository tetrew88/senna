"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_systemStockageNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SystemStockageNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SystemStockageNotConform
    target = SystemStockageTarget()
