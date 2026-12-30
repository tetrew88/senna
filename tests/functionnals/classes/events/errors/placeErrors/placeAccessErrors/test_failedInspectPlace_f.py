"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeAccessErrors.failedInspectPlace import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectPlace_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectPlace

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectPlace
    target = PlaceTarget()