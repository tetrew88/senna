"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileTagsErrors.failedRemoveDomicileTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveDomicileTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveDomicileTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveDomicileTag
    target = DomicileTarget()