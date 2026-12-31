"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.elementManagerErrors.elementManagerStateErrors.failedCheckElementManagerConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckElementManagerConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckElementManagerConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckElementManagerConformity
    target = ElementManagerTarget()