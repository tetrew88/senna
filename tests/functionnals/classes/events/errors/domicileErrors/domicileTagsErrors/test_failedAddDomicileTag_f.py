"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileTagsErrors.failedAddDomicileTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddDomicileTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddDomicileTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddDomicileTag
    target = DomicileTarget()