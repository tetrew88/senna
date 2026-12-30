"""extra import"""
import unittest

"""core imports"""
from classes.events.domicileEvents.domicileTagsEvents.domicileTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_domicileTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the DomicileTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = DomicileTagsUpdated
    target = DomicileTarget()