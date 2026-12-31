"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerMetadataErrors.failedUpdateElementManagerIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateElementManagerIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateElementManagerIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateElementManagerIdentity
    target = ElementManagerTarget()