"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileTagsErrors.failedRemoveDomicileTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveDomicileTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveDomicileTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveDomicileTag
    target = DomicileTarget()