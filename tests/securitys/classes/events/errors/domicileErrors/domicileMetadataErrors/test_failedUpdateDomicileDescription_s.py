"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileMetadataErrors.failedUpdateDomicileDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateDomicileDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateDomicileDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateDomicileDescription
    target = DomicileTarget()