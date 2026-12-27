"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.logFileEvents.jsonLogFileEvents.jsonLogFileMetadataEvents.jsonLogFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonLogFileSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonLogFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonLogFileSourceNameUpdated
    target = JsonLogFileTarget()
