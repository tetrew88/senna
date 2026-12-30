"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileSerializationErrors.failedDeserializeDomicile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeDomicile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeDomicile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeDomicile
    target = DomicileTarget()