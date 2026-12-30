"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileOperationErrors.failedAddDomicilePlace import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddDomicilePlace_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddDomicilePlace

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddDomicilePlace
    target = DomicileTarget()