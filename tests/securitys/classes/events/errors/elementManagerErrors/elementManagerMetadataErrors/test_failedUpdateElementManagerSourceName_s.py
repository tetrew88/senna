"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerMetadataErrors.failedUpdateElementManagerSourceName import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateElementManagerSourceName_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateElementManagerSourceName

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateElementManagerSourceName
    target = ElementManagerTarget()