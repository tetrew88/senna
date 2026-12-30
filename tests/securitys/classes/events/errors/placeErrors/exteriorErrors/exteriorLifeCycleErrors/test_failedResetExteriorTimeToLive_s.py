"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorLifeCycleErrors.failedResetExteriorTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetExteriorTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetExteriorTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetExteriorTimeToLive
    target = ExteriorTarget()