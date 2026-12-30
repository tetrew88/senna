"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileTagsEvents.domicileTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_domicileTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the DomicileTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = DomicileTagsUpdated
    target = DomicileTarget()