"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramAccessErrors.failedInspectRam import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectRam_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectRam

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectRam
    target = RamTarget()
