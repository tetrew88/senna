"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileOperationErrors.failedRemoveDomicilePlace import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveDomicilePlace_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveDomicilePlace

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveDomicilePlace
    target = DomicileTarget()