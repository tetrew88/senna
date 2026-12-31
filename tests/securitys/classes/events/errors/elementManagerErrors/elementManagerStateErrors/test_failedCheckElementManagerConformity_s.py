"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.failedCheckElementManagerConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckElementManagerConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckElementManagerConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckElementManagerConformity
    target = ElementManagerTarget()