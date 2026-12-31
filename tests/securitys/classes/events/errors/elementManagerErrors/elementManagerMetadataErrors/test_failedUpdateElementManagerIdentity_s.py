"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerMetadataErrors.failedUpdateElementManagerIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateElementManagerIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateElementManagerIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateElementManagerIdentity
    target = ElementManagerTarget()