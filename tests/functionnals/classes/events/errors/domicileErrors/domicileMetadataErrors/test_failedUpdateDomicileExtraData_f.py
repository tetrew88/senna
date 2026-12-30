"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileMetadataErrors.failedUpdateDomicileExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateDomicileExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateDomicileExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateDomicileExtraData
    target = DomicileTarget()