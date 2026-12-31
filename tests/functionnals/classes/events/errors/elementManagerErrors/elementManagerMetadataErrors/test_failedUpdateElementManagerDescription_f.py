"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerMetadataErrors.failedUpdateElementManagerDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateElementManagerDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateElementManagerDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateElementManagerDescription
    target = ElementManagerTarget()