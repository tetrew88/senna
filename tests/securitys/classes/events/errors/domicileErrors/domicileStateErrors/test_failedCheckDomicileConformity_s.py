"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.failedCheckDomicileConformity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCheckDomicileConformity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCheckDomicileConformity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCheckDomicileConformity
    target = DomicileTarget()