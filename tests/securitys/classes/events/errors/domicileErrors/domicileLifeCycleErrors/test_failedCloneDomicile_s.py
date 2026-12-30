"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileLifeCycleErrors.failedCloneDomicile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneDomicile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneDomicile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneDomicile
    target = DomicileTarget()