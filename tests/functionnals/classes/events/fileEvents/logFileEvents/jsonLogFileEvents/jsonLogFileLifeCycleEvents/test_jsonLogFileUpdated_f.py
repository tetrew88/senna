"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileLifeCycleEvents.jsonLogFileUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileUpdated
    target = JsonLogFileTarget()
