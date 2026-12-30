"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileTagsErrors.failedUpdateDomicileTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateDomicileTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateDomicileTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateDomicileTags
    target = DomicileTarget()