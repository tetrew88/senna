"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_ramNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the RamNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = RamNotConform
    target = RamTarget()
