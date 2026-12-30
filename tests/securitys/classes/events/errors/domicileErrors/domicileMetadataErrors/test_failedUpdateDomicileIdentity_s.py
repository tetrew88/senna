"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileMetadataErrors.failedUpdateDomicileIdentity import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateDomicileIdentity_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateDomicileIdentity

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateDomicileIdentity
    target = DomicileTarget()