"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileTagsErrors.failedAddDomicileTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddDomicileTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddDomicileTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddDomicileTag
    target = DomicileTarget()