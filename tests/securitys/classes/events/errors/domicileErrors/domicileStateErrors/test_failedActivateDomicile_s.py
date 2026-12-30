"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.failedActivateDomicile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateDomicile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateDomicile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateDomicile
    target = DomicileTarget()