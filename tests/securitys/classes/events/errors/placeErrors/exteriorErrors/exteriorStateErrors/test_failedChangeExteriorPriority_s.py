"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.placeErrors.exteriorErrors.exteriorStateErrors.failedChangeExteriorPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeExteriorPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeExteriorPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeExteriorPriority
    target = ExteriorTarget()