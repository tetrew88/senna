"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileStateErrors.failedCheckDomicileConformity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedCheckDomicileConformity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedCheckDomicileConformity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedCheckDomicileConformity
    target = DomicileTarget()