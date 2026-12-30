"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileAccessErrors.failedInspectDomicile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectDomicile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectDomicile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectDomicile
    target = DomicileTarget()