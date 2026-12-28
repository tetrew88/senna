"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessTagsEvents.sennaProcessTagAdded import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessTagAdded_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessTagAdded

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessTagAdded
    target = SennaProcessTarget()
