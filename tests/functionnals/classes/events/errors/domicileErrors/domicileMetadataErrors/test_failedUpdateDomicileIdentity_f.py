"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileMetadataErrors.failedUpdateDomicileIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateDomicileIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateDomicileIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateDomicileIdentity
    target = DomicileTarget()