"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.failedChangeElementManagerPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeElementManagerPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeElementManagerPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeElementManagerPriority
    target = ElementManagerTarget()