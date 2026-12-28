"""extra import"""
import unittest

"""core imports"""
from classes.events.processEvents.externalProcessEvents.externalProcessTagsEvents.externalProcessTagsEvent import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessTagsEvent_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessTagsEvent

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessTagsEvent
    target = ExternalProcessTarget()
