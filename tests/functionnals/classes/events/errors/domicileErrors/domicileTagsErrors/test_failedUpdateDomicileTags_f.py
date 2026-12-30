"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileTagsErrors.failedUpdateDomicileTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateDomicileTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateDomicileTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateDomicileTags
    target = DomicileTarget()