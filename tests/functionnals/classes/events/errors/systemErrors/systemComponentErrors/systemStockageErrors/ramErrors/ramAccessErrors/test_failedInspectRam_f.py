"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramAccessErrors.failedInspectRam import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectRam_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectRam

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectRam
    target = RamTarget()
