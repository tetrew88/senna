"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileTagsEvents.domicileTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileTagAdded
    target = DomicileTarget()