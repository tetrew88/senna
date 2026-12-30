"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorLifeCycleErrors.failedResetExteriorTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetExteriorTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetExteriorTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetExteriorTimeToLive
    target = ExteriorTarget()