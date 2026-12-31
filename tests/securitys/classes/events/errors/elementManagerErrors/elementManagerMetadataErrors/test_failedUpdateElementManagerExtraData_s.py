"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerMetadataErrors.failedUpdateElementManagerExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateElementManagerExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateElementManagerExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateElementManagerExtraData
    target = ElementManagerTarget()