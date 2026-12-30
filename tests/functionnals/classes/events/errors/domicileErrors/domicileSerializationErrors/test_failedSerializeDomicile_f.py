"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileSerializationErrors.failedSerializeDomicile import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeDomicile_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeDomicile

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeDomicile
    target = DomicileTarget()