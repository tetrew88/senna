"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.systemStockageNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_systemStockageNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SystemStockageNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SystemStockageNotConform
    target = SystemStockageTarget()
