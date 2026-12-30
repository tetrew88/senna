"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorLifeCycleErrors.failedUpdateExteriorTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateExteriorTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateExteriorTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateExteriorTimeToLive
    target = ExteriorTarget()