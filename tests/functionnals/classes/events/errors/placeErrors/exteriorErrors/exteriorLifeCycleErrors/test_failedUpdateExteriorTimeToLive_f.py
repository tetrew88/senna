"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorLifeCycleErrors.failedUpdateExteriorTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateExteriorTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateExteriorTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateExteriorTimeToLive
    target = ExteriorTarget()