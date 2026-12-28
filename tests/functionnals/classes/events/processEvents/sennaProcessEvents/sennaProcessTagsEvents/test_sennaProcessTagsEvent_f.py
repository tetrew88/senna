"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.sennaProcessEvents.sennaProcessTagsEvents.sennaProcessTagsEvent import *
from tests.commons.commonTargetEventTests_f import *

class Test_sennaProcessTagsEvent_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the SennaProcessTagsEvent

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = SennaProcessTagsEvent
    target = SennaProcessTarget()
