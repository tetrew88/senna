"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileMetadataErrors.failedUpdateDomicileDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateDomicileDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateDomicileDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateDomicileDescription
    target = DomicileTarget()