"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileSerializationErrors.failedSerializeDomicile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeDomicile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeDomicile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeDomicile
    target = DomicileTarget()