"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerAccessErrors.failedCheckElementManagerChecksum import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckElementManagerChecksum_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckElementManagerChecksum

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckElementManagerChecksum
    target = ElementManagerTarget()