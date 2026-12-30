"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileMetadataErrors.failedUpdateDomicileExtraData import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateDomicileExtraData_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateDomicileExtraData

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateDomicileExtraData
    target = DomicileTarget()