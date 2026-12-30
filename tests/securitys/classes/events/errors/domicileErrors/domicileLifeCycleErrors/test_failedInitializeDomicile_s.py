"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileLifeCycleErrors.failedInitializeDomicile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeDomicile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeDomicile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeDomicile
    target = DomicileTarget()