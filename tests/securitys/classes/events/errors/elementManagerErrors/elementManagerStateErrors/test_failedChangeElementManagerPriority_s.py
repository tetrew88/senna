"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.failedChangeElementManagerPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeElementManagerPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeElementManagerPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeElementManagerPriority
    target = ElementManagerTarget()