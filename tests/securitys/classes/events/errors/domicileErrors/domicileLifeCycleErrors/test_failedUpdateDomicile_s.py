"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileLifeCycleErrors.failedUpdateDomicile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateDomicile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateDomicile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateDomicile
    target = DomicileTarget()