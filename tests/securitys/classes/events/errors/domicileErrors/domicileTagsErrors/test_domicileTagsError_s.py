"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.domicileErrors.domicileTagsErrors.domicileTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileTagsError
    target = DomicileTarget()