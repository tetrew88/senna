"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerMetadataErrors.failedUpdateElementManagerDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateElementManagerDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateElementManagerDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateElementManagerDescription
    target = ElementManagerTarget()