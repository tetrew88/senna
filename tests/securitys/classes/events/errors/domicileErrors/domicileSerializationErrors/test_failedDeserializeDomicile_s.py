"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileSerializationErrors.failedDeserializeDomicile import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeDomicile_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeDomicile

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeDomicile
    target = DomicileTarget()