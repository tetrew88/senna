"""extra import"""
import unittest

"""core imports"""
from classes.events.eventEvents.eventMetadataEvents.eventSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_eventSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the EventSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = EventSourceNameUpdated
    target = EventTarget()
