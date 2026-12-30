"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.placeAccessErrors.failedInspectPlace import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectPlace_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectPlace

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectPlace
    target = PlaceTarget()