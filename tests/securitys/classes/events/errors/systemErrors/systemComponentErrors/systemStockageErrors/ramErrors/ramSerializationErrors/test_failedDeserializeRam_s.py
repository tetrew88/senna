"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemStockageErrors.ramErrors.ramSerializationErrors.failedDeserializeRam import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeRam_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeRam

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeRam
    target = RamTarget()
