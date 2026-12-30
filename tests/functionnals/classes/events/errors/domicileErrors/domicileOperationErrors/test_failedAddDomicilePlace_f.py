"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileOperationErrors.failedAddDomicilePlace import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddDomicilePlace_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddDomicilePlace

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddDomicilePlace
    target = DomicileTarget()