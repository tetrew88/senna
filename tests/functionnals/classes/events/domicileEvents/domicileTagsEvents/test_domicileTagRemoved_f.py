"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileTagsEvents.domicileTagRemoved import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileTagRemoved_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileTagRemoved

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileTagRemoved
    target = DomicileTarget()